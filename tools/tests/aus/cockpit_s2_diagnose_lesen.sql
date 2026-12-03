-- COCKPIT-S2: Diagnose „Nachprüfungskarte möglich?“ für das Testkind – REINE SELECT-Abfrage (ein JSON), schreibt nichts, keine temporären Objekte.
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py. Braucht nur COCKPIT-S1 (live): die Größen von schule.cockpit_np_karten sind hier ausgeschrieben.
-- Testkind = erstes aktives Kind mit ist_test (nur ID). Je gelandeter Etappe die Gründe, warum keine Karte möglich wäre:
--   nicht_geprueft (Einheit nicht geprüft/freigegeben), heute_dran, offene_mischkarte_aktuell (jünger als 24 h – blockiert auch nach dem Nachtrag),
--   offene_mischkarte_veraltet (älter als 24 h, noch nicht als verfallen markiert – blockierte bis Stand 2b25775e, jetzt nicht mehr),
--   keine_uebung_stufe_2_3, nicht_zaehlend, keine_kandidaten (alle übrigen sind Fehler-Aufgaben oder die Neue Aufgabe);
--   tageshoechstzahl: aktuelle offene Mischkarten aller Etappen >= Regel (obere Schätzung; gezählt werden nur Etappen mit offener Nachprüfung).
with kind as (select l.id from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1),
  et as (select k.einheit_id e, k.lernziel lz, e.status from kind join schule.karte_stand k on k.lernender_id = kind.id and k.sitzt join schule.einheit e on e.id = k.einheit_id),
  b as (select b.einheit_id, b.lernziel, b.aufgabe_id, max(b.stufe) stufe from kind cross join lateral schule.cockpit_bearbeitungen(kind.id, date '2000-01-01') b
         where b.falsch or b.selbst_berichtigt group by 1, 2, 3),
  ma as (select a.einheit_id e, a.variante_gruppe lz, m.ausgegeben_am >= now() - interval '24 hours' aktuell from kind
           join schule.misch_ausgabe m on m.lernender_id = kind.id and m.eingeloest_am is null and m.verfallen_am is null join schule.aufgabe a on a.id = m.aufgabe_id),
  e2 as (select et.*, (select coalesce(array_agg(b.aufgabe_id order by b.aufgabe_id), '{}') from b where b.einheit_id = et.e and b.lernziel = et.lz) fa,
                (select coalesce(max(b.stufe), 2) from b where b.einheit_id = et.e and b.lernziel = et.lz) st,
                schule.etappe_heute_beantwortet((select id from kind), et.e, et.lz) heute_dran,
                (select count(*) from ma where ma.e = et.e and ma.lz = et.lz and ma.aktuell) misch_aktuell,
                (select count(*) from ma where ma.e = et.e and ma.lz = et.lz and not ma.aktuell) misch_veraltet,
                (select count(*) from schule.aufgabe a where a.einheit_id = et.e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3)) n_uebung,
                (select count(*) from schule.aufgabe a where a.einheit_id = et.e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3)
                    and schule.aufgabe_zaehlt(a)) n_zaehlend
           from et),
  e3 as (select e2.*, (select a.id from schule.aufgabe a, kind
                        where a.einheit_id = e2.e and a.variante_gruppe = e2.lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
                          and least(greatest(coalesce(a.stufe, 2), 1), 3) >= e2.st and not (a.id = any(e2.fa))
                        order by (select max(v.am) from schule.versuch v where v.lernender_id = kind.id and v.aufgabe_id = a.id) nulls first, a.stufe, a.id limit 1) neu
           from e2),
  e4 as (select e3.*, (select count(*) from schule.aufgabe a where a.einheit_id = e3.e and a.variante_gruppe = e3.lz and a.pool = 'uebung' and a.freigegeben
                          and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(e3.fa)) and a.id is distinct from e3.neu) kandidaten
           from e3),
  e5 as (select e4.*, array_remove(array[
                  case when e4.status not in ('geprueft', 'freigegeben') then 'nicht_geprueft' end,
                  case when e4.heute_dran then 'heute_dran' end,
                  case when e4.misch_aktuell > 0 then 'offene_mischkarte_aktuell' end,
                  case when e4.misch_veraltet > 0 then 'offene_mischkarte_veraltet' end,
                  case when e4.n_uebung = 0 then 'keine_uebung_stufe_2_3' end,
                  case when e4.n_uebung > 0 and e4.n_zaehlend = 0 then 'nicht_zaehlend' end,
                  case when e4.n_zaehlend > 0 and e4.kandidaten = 0 then 'keine_kandidaten' end,
                  case when (select count(*) from ma where ma.aktuell) >= schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) then 'tageshoechstzahl' end], null) gruende
           from e4)
select jsonb_build_object(
  'kind_id', (select id from kind),
  'regel_je_lerntag', schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3),
  'offene_mischkarten', jsonb_build_object('aktuell', (select count(*) from ma where ma.aktuell), 'veraltet', (select count(*) from ma where not ma.aktuell),
                                           'aelteste', (select min(m.ausgegeben_am) from kind join schule.misch_ausgabe m on m.lernender_id = kind.id and m.eingeloest_am is null and m.verfallen_am is null)),
  'etappen_gelandet', (select count(*) from e5),
  -- nach dem Nachtrag (veraltete offene Mischkarten blockieren nicht mehr) bzw. vorher
  'etappen_mit_karte_moeglich', (select count(*) from e5 where cardinality(array_remove(e5.gruende, 'offene_mischkarte_veraltet')) = 0),
  'etappen_mit_karte_moeglich_vorher', (select count(*) from e5 where cardinality(e5.gruende) = 0),
  -- die neue Probe schließt offene Mischkarten der gewählten Etappe in ihrer Untertransaktion ab: sie braucht nur Status, nicht heute dran, Kandidaten
  'probe_waehlt', (select jsonb_build_object('einheit_id', e5.e, 'lernziel', e5.lz) from e5
                    where e5.status in ('geprueft', 'freigegeben') and not e5.heute_dran and e5.kandidaten > 0 order by e5.e, e5.lz limit 1),
  'etappen', (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', e5.e, 'lernziel', e5.lz, 'gruende', to_jsonb(e5.gruende), 'kandidaten', e5.kandidaten,
                 'aufgaben_uebung_2_3', e5.n_uebung, 'fehler_aufgaben', cardinality(e5.fa), 'neue_aufgabe', e5.neu, 'offene_mischkarten', e5.misch_aktuell + e5.misch_veraltet)
                 order by e5.e, e5.lz), '[]'::jsonb) from e5))::text diagnose;
